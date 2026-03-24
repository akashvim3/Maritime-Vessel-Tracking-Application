// AlertPanel Component
'use client';

import { useEffect, useState } from 'react';
import { Alert } from '@/types';
import { AlertCircle, CheckCircle2, XCircle } from 'lucide-react';
import { apiClient } from '@/services/api';

export default function AlertPanel() {
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadAlerts();
  }, []);

  const loadAlerts = async () => {
    try {
      const response = await apiClient.getCriticalAlerts();
      setAlerts(response.data.slice(0, 5)); // Show latest 5
    } catch (error) {
      console.error('Error loading alerts:', error);
    } finally {
      setLoading(false);
    }
  };

  const getSeverityColor = (severity: string) => {
    switch (severity) {
      case 'critical':
        return 'bg-red-500/20 border-red-500/50';
      case 'warning':
        return 'bg-yellow-500/20 border-yellow-500/50';
      default:
        return 'bg-blue-500/20 border-blue-500/50';
    }
  };

  return (
    <div className="maritime-card">
      <div className="flex items-center gap-2 mb-4">
        <AlertCircle className="w-5 h-5 text-red-400" />
        <h3 className="text-lg font-semibold text-white">Recent Alerts</h3>
        <span className="ml-auto px-2 py-1 bg-red-500/20 rounded text-xs font-semibold text-red-300">
          {alerts.length}
        </span>
      </div>

      {loading ? (
        <p className="text-gray-400 text-center py-4">Loading alerts...</p>
      ) : alerts.length === 0 ? (
        <div className="flex items-center gap-2 py-4 text-green-400">
          <CheckCircle2 className="w-5 h-5" />
          <p>All systems normal</p>
        </div>
      ) : (
        <div className="space-y-3">
          {alerts.map((alert) => (
            <div
              key={alert.id}
              className={`p-3 rounded-lg border ${getSeverityColor(alert.severity)}`}
            >
              <div className="flex items-start gap-2">
                {alert.severity === 'critical' ? (
                  <XCircle className="w-4 h-4 text-red-400 mt-0.5 flex-shrink-0" />
                ) : (
                  <AlertCircle className="w-4 h-4 text-yellow-400 mt-0.5 flex-shrink-0" />
                )}
                <div className="flex-1">
                  <p className="text-sm font-semibold text-white">{alert.title}</p>
                  <p className="text-xs text-gray-400">{alert.description}</p>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

