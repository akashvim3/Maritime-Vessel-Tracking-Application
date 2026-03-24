// VesselCard Component
'use client';

import Link from 'next/link';
import { Vessel } from '@/types';
import { Ship, Gauge, Compass, Target } from 'lucide-react';

export default function VesselCard({ vessel }: { vessel: Vessel }) {
  return (
    <Link href={`/vessels/${vessel.id}`}>
      <div className="maritime-card group cursor-pointer">
        <div className="flex items-start justify-between mb-4">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-blue-600 rounded-lg">
              <Ship className="w-5 h-5 text-white" />
            </div>
            <div>
              <h3 className="text-lg font-semibold text-white">{vessel.name}</h3>
              <p className="text-sm text-gray-400">MMSI: {vessel.mmsi}</p>
            </div>
          </div>
          <span className={`px-3 py-1 rounded-full text-xs font-semibold ${
            vessel.is_active
              ? 'bg-green-500/20 text-green-300'
              : 'bg-gray-500/20 text-gray-300'
          }`}>
            {vessel.is_active ? 'Active' : 'Inactive'}
          </span>
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div className="flex items-center gap-2">
            <Gauge className="w-4 h-4 text-blue-400" />
            <div>
              <p className="text-xs text-gray-500">Speed</p>
              <p className="text-sm font-semibold text-white">{vessel.speed} kt</p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <Compass className="w-4 h-4 text-blue-400" />
            <div>
              <p className="text-xs text-gray-500">Course</p>
              <p className="text-sm font-semibold text-white">{vessel.course || 'N/A'}°</p>
            </div>
          </div>
          <div className="flex items-center gap-2 col-span-2">
            <Target className="w-4 h-4 text-blue-400" />
            <div className="flex-1">
              <p className="text-xs text-gray-500">Destination</p>
              <p className="text-sm font-semibold text-white truncate">{vessel.destination || 'N/A'}</p>
            </div>
          </div>
        </div>

        <div className="mt-4 pt-4 border-t border-blue-500/20 flex justify-between text-xs text-gray-400">
          <span>Type: {vessel.vessel_type}</span>
          <span>Flag: {vessel.flag}</span>
        </div>
      </div>
    </Link>
  );
}

