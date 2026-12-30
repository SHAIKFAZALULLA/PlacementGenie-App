const defaultApiBase = import.meta.env.PROD ? '/api/v1' : 'http://127.0.0.1:8000/api/v1';
const API_BASE = (import.meta.env.VITE_API_BASE_URL || defaultApiBase).replace(/\/$/, '');
export function getToken(){ return localStorage.getItem('placementgenie_token'); }
export function setToken(token:string){ localStorage.setItem('placementgenie_token',token); }
export function clearToken(){ localStorage.removeItem('placementgenie_token'); }
export async function request<T>(path:string, options:RequestInit={}) : Promise<T> {
  const headers = new Headers(options.headers);
  if (!(options.body instanceof FormData) && options.body !== undefined) headers.set('Content-Type','application/json');
  const token=getToken(); if(token) headers.set('Authorization',`Bearer ${token}`);
  const res=await fetch(`${API_BASE}${path}`,{...options,headers});
  if(!res.ok){ let detail=`Request failed (${res.status})`; try{const body=await res.json(); detail=body.detail || detail;}catch{} throw new Error(detail); }
  if(res.status===204) return undefined as T;
  return res.json() as Promise<T>;
}
