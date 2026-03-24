'use client';

import { useEffect } from 'react';
import { useAuthStore } from '@/store';

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const loadFromStorage = useAuthStore((state) => state.loadFromStorage);

  useEffect(() => {
    loadFromStorage();
  }, [loadFromStorage]);

  return (
    <html lang="en">
      <head>
        <meta charSet="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>Maritime Vessel Tracking</title>
        <meta name="description" content="Real-time maritime vessel tracking and management system" />
      </head>
      <body className="bg-white dark:bg-maritime-dark text-gray-900 dark:text-gray-100">
        {children}
      </body>
    </html>
  );
}

