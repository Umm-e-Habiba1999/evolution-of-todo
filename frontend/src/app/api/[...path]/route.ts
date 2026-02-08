// src/app/api/[...path]/route.ts
import { NextRequest } from 'next/server';

// This API route acts as a proxy to forward requests to the backend
export async function GET(request: NextRequest, { params }: { params: { path: string[] } }) {
  const backendUrl = process.env.BACKEND_URL || 'http://localhost:8000';
  const path = params.path.join('/');
  const url = `${backendUrl}/api/${path}`;
  
  const token = request.headers.get('authorization');
  
  const response = await fetch(url, {
    headers: {
      ...(token && { 'Authorization': token }),
      'Content-Type': 'application/json',
    },
  });
  
  const data = await response.json();
  
  return new Response(JSON.stringify(data), {
    status: response.status,
    headers: { 'Content-Type': 'application/json' },
  });
}

export async function POST(request: NextRequest, { params }: { params: { path: string[] } }) {
  const backendUrl = process.env.BACKEND_URL || 'http://localhost:8000';
  const path = params.path.join('/');
  const url = `${backendUrl}/api/${path}`;
  
  const token = request.headers.get('authorization');
  const body = await request.json();
  
  const response = await fetch(url, {
    method: 'POST',
    headers: {
      ...(token && { 'Authorization': token }),
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(body),
  });
  
  const data = await response.json();
  
  return new Response(JSON.stringify(data), {
    status: response.status,
    headers: { 'Content-Type': 'application/json' },
  });
}

export async function PUT(request: NextRequest, { params }: { params: { path: string[] } }) {
  const backendUrl = process.env.BACKEND_URL || 'http://localhost:8000';
  const path = params.path.join('/');
  const url = `${backendUrl}/api/${path}`;
  
  const token = request.headers.get('authorization');
  const body = await request.json();
  
  const response = await fetch(url, {
    method: 'PUT',
    headers: {
      ...(token && { 'Authorization': token }),
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(body),
  });
  
  const data = await response.json();
  
  return new Response(JSON.stringify(data), {
    status: response.status,
    headers: { 'Content-Type': 'application/json' },
  });
}

export async function PATCH(request: NextRequest, { params }: { params: { path: string[] } }) {
  const backendUrl = process.env.BACKEND_URL || 'http://localhost:8000';
  const path = params.path.join('/');
  const url = `${backendUrl}/api/${path}`;
  
  const token = request.headers.get('authorization');
  const body = await request.json();
  
  const response = await fetch(url, {
    method: 'PATCH',
    headers: {
      ...(token && { 'Authorization': token }),
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(body),
  });
  
  const data = await response.json();
  
  return new Response(JSON.stringify(data), {
    status: response.status,
    headers: { 'Content-Type': 'application/json' },
  });
}

export async function DELETE(request: NextRequest, { params }: { params: { path: string[] } }) {
  const backendUrl = process.env.BACKEND_URL || 'http://localhost:8000';
  const path = params.path.join('/');
  const url = `${backendUrl}/api/${path}`;
  
  const token = request.headers.get('authorization');
  
  const response = await fetch(url, {
    method: 'DELETE',
    headers: {
      ...(token && { 'Authorization': token }),
    },
  });
  
  return new Response(null, {
    status: response.status,
  });
}