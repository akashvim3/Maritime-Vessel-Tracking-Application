// Map Component
'use client';

import { useEffect, useRef } from 'react';
import { MapPin } from 'lucide-react';

export default function Map() {
  const mapContainer = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // Placeholder for Mapbox/Leaflet integration
    // This would be implemented with actual map library
    if (mapContainer.current) {
      mapContainer.current.innerHTML = `
        <div style="width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%); border-radius: 8px;">
          <div style="text-align: center;">
            <div style="font-size: 48px; margin-bottom: 16px;">🗺️</div>
            <p style="color: #9ca3af; font-size: 16px;">Interactive Map Coming Soon</p>
            <p style="color: #6b7280; font-size: 12px; margin-top: 8px;">Mapbox GL integration in progress</p>
          </div>
        </div>
      `;
    }
  }, []);

  return (
    <div className="maritime-card p-0 overflow-hidden h-[500px]">
      <div className="flex items-center gap-2 p-4 border-b border-blue-500/20">
        <MapPin className="w-5 h-5 text-blue-400" />
        <h3 className="text-lg font-semibold text-white">Live Vessel Map</h3>
      </div>
      <div ref={mapContainer} className="w-full h-[calc(100%-60px)]" />
    </div>
  );
}

