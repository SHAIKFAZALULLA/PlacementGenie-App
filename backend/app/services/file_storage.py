from pathlib import Path
import os
from uuid import uuid4
from zipfile import BadZipFile, ZipFile

from fastapi import UploadFile

from app.core.config import get_settings


settings = get_settings()


ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
}


ALLOWED_CONTENT_TYPES = {
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}


def get_upload_directory() -> Path:
    directory = Path(settings.upload_directory)

    if not directory.is_absolute():
        base_directory = Path("/tmp") if os.getenv("VERCEL") else Path.cwd()
        directory = base_directory / directory

    directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    return directory


def validate_resume_file(
    filename: str | None,
    content_type: str | None,
) -> str:
    if not filename:
        raise ValueError("A filename is required.")

    original_extension = Path(filename).suffix.lower()

    if original_extension not in ALLOWED_EXTENSIONS:
        raise ValueError(
            "Unsupported resume format. "
            "Only PDF and DOCX files are accepted."
        )

    if content_type not in ALLOWED_CONTENT_TYPES:
        raise ValueError(
            "Invalid resume content type."
        )

    return original_extension



def validate_file_signature(
    file_path: Path,
    extension: str,
) -> None:
    """Validate that the uploaded bytes match the declared file type."""
    if extension == ".pdf":
        with file_path.open("rb") as input_file:
            signature = input_file.read(5)

        if signature != b"%PDF-":
            raise ValueError("The uploaded file is not a valid PDF.")
        return

    if extension == ".docx":
        try:
            with ZipFile(file_path) as archive:
                names = set(archive.namelist())
                required = {"[Content_Types].xml", "word/document.xml"}
                if not required.issubset(names):
                    raise ValueError("The uploaded file is not a valid DOCX document.")
        except BadZipFile as exc:
            raise ValueError("The uploaded file is not a valid DOCX document.") from exc
        return

    raise ValueError("Unsupported resume format.")

def create_safe_filename(extension: str) -> str:
    return f"{uuid4().hex}{extension}"


async def save_upload(
    upload_file: UploadFile,
) -> tuple[str, int]:
    extension = validate_resume_file(
        upload_file.filename,
        upload_file.content_type,
    )

    safe_filename = create_safe_filename(
        extension,
    )

    upload_directory = get_upload_directory()

    destination = upload_directory / safe_filename

    total_bytes = 0

    with destination.open("wb") as output_file:
        while True:
            chunk = await upload_file.read(1024 * 1024)

            if not chunk:
                break

            total_bytes += len(chunk)

            if total_bytes > settings.max_resume_size_bytes:
                output_file.close()

                try:
                    destination.unlink()
                except FileNotFoundError:
                    pass

                raise ValueError(
                    f"Resume exceeds the maximum allowed "
                    f"size of {settings.max_resume_size_mb} MB."
                )

            output_file.write(chunk)

    try:
        validate_file_signature(destination, extension)
    except ValueError:
        destination.unlink(missing_ok=True)
        raise

    return str(destination), total_bytes
