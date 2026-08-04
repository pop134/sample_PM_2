import { api, tokenStore } from './client';
import type { TokenPair, User } from './types';

export async function register(email: string, password: string, displayName?: string): Promise<User> {
  const { data } = await api.post<User>('/auth/register', {
    email,
    password,
    display_name: displayName || null,
  });
  return data;
}

export async function login(email: string, password: string): Promise<TokenPair> {
  // Backend uses the OAuth2 password flow: form-encoded, `username` = email.
  const form = new URLSearchParams({ username: email, password });
  const { data } = await api.post<TokenPair>('/auth/login', form, {
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  });
  tokenStore.set(data.access_token, data.refresh_token);
  return data;
}

export async function getCurrentUser(): Promise<User> {
  const { data } = await api.get<User>('/users/me');
  return data;
}

export function logout(): void {
  tokenStore.clear();
}
