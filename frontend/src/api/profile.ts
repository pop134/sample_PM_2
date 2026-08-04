import { api } from './client';
import type { Profile } from './types';

export type ProfileUpdate = Partial<Omit<Profile, 'id' | 'user_id'>>;

export async function getProfile(): Promise<Profile> {
  const { data } = await api.get<Profile>('/profile');
  return data;
}

export async function updateProfile(update: ProfileUpdate): Promise<Profile> {
  const { data } = await api.put<Profile>('/profile', update);
  return data;
}
