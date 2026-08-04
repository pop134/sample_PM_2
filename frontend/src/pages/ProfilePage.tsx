import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { FormEvent, useEffect, useState } from 'react';

import { getProfile, updateProfile, type ProfileUpdate } from '../api/profile';
import type { Sex, UnitSystem } from '../api/types';
import { useAuth } from '../context/AuthContext';

const SEX_OPTIONS: { value: Sex; label: string }[] = [
  { value: 'male', label: 'Male' },
  { value: 'female', label: 'Female' },
  { value: 'other', label: 'Other' },
  { value: 'prefer_not_to_say', label: 'Prefer not to say' },
];

export function ProfilePage() {
  const queryClient = useQueryClient();
  const { refreshUser } = useAuth();
  const { data: profile, isLoading } = useQuery({ queryKey: ['profile'], queryFn: getProfile });

  const [form, setForm] = useState<ProfileUpdate>({});
  const [saved, setSaved] = useState(false);

  useEffect(() => {
    if (profile) {
      setForm({
        display_name: profile.display_name,
        sex: profile.sex,
        height_cm: profile.height_cm,
        birth_date: profile.birth_date,
        units: profile.units,
      });
    }
  }, [profile]);

  const mutation = useMutation({
    mutationFn: (update: ProfileUpdate) => updateProfile(update),
    onSuccess: async () => {
      setSaved(true);
      await queryClient.invalidateQueries({ queryKey: ['profile'] });
      await refreshUser();
    },
  });

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    setSaved(false);
    mutation.mutate(form);
  };

  if (isLoading) return <div className="centered">Loading profile…</div>;

  return (
    <section className="profile">
      <h1>Profile & preferences</h1>
      <form onSubmit={handleSubmit} className="stacked-form">
        <label>
          Display name
          <input
            value={form.display_name ?? ''}
            onChange={(e) => setForm({ ...form, display_name: e.target.value })}
          />
        </label>
        <label>
          Sex
          <select
            value={form.sex ?? ''}
            onChange={(e) => setForm({ ...form, sex: (e.target.value || null) as Sex | null })}
          >
            <option value="">—</option>
            {SEX_OPTIONS.map((o) => (
              <option key={o.value} value={o.value}>
                {o.label}
              </option>
            ))}
          </select>
        </label>
        <label>
          Height (cm)
          <input
            type="number"
            step="0.1"
            min="1"
            value={form.height_cm ?? ''}
            onChange={(e) =>
              setForm({ ...form, height_cm: e.target.value ? Number(e.target.value) : null })
            }
          />
        </label>
        <label>
          Birth date
          <input
            type="date"
            value={form.birth_date ?? ''}
            onChange={(e) => setForm({ ...form, birth_date: e.target.value || null })}
          />
        </label>
        <label>
          Units
          <select
            value={form.units ?? 'metric'}
            onChange={(e) => setForm({ ...form, units: e.target.value as UnitSystem })}
          >
            <option value="metric">Metric (kg, cm)</option>
            <option value="imperial">Imperial (lb, in)</option>
          </select>
        </label>
        <button type="submit" disabled={mutation.isPending}>
          {mutation.isPending ? 'Saving…' : 'Save changes'}
        </button>
        {saved && <p className="form-success" role="status">Profile saved.</p>}
        {mutation.isError && <p className="form-error" role="alert">Could not save profile.</p>}
      </form>
    </section>
  );
}
