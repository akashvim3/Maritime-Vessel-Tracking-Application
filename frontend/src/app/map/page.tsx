'use client';

export default function MapPage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-maritime-dark to-blue-900 p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-4xl font-bold text-white mb-4">Live Vessel Map</h1>
        <div className="bg-blue-950/50 border border-blue-500/20 rounded-lg p-8 h-[600px] flex items-center justify-center">
          <div className="text-center">
            <p className="text-gray-400 text-lg">📍 Interactive map coming soon</p>
            <p className="text-gray-500 mt-2">Mapbox GL integration will display real-time vessel positions</p>
          </div>
        </div>
      </div>
    </div>
  );
}

