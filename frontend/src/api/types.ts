export type UnitSystem = 'metric' | 'imperial';
export type Sex = 'male' | 'female' | 'other' | 'prefer_not_to_say';

export interface Profile {
  id: number;
  user_id: number;
  display_name: string | null;
  sex: Sex | null;
  height_cm: number | null;
  birth_date: string | null;
  units: UnitSystem;
}

export interface User {
  id: number;
  email: string;
  is_active: boolean;
  is_verified: boolean;
  profile: Profile | null;
}

export interface TokenPair {
  access_token: string;
  refresh_token: string;
  token_type: string;
}
