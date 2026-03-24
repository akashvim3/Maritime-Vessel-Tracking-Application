'use client';

import Link from 'next/link';
import { motion } from 'framer-motion';
import { Ship, MapPin, Bell, BarChart3, LogIn, ArrowRight } from 'lucide-react';

const features = [
  {
    icon: Ship,
    title: 'Live Vessel Tracking',
    description: 'Real-time tracking of vessels with position updates, speed, and course information',
  },
  {
    icon: MapPin,
    title: 'Interactive Map',
    description: 'Advanced map interface with vessel clustering and route history playback',
  },
  {
    icon: Bell,
    title: 'Smart Alerts',
    description: 'Geo-fencing, ETA delays, and collision risk alerts with WebSocket updates',
  },
  {
    icon: BarChart3,
    title: 'Analytics Dashboard',
    description: 'Comprehensive analytics on vessel traffic, trends, and predictive insights',
  },
];

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-maritime-dark via-blue-900 to-maritime-dark text-white">
      {/* Navigation */}
      <nav className="flex justify-between items-center p-6 border-b border-blue-500/20">
        <Link href="/" className="flex items-center gap-2 text-2xl font-bold">
          <Ship className="w-8 h-8 text-blue-400" />
          <span>Maritime Tracking</span>
        </Link>
        <div className="flex gap-4">
          <Link href="/login" className="flex items-center gap-2 px-6 py-2 rounded-lg bg-blue-600 hover:bg-blue-700 transition">
            <LogIn className="w-4 h-4" />
            Login
          </Link>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="min-h-[600px] flex items-center justify-center px-6 py-20">
        <motion.div
          className="text-center max-w-4xl"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
        >
          <h1 className="text-5xl md:text-7xl font-bold mb-6 bg-gradient-to-r from-blue-400 to-cyan-300 bg-clip-text text-transparent">
            Maritime Vessel Tracking
          </h1>
          <p className="text-xl text-gray-300 mb-8">
            Real-time tracking, intelligent alerts, and comprehensive analytics for maritime operations
          </p>
          <div className="flex gap-4 justify-center">
            <Link
              href="/map"
              className="flex items-center gap-2 px-8 py-3 bg-gradient-to-r from-blue-500 to-blue-600 rounded-lg hover:from-blue-600 hover:to-blue-700 transition text-lg font-semibold"
            >
              View Live Map
              <ArrowRight className="w-5 h-5" />
            </Link>
            <Link
              href="/login"
              className="px-8 py-3 border border-blue-400 rounded-lg hover:bg-blue-500/10 transition text-lg font-semibold"
            >
              Get Started
            </Link>
          </div>
        </motion.div>
      </section>

      {/* Features Section */}
      <section className="py-20 px-6 bg-blue-950/30 backdrop-blur">
        <div className="max-w-6xl mx-auto">
          <h2 className="text-4xl font-bold text-center mb-16">Key Features</h2>
          <div className="grid md:grid-cols-2 gap-8">
            {features.map((feature, index) => {
              const Icon = feature.icon;
              return (
                <motion.div
                  key={index}
                  className="p-6 rounded-lg border border-blue-500/20 bg-blue-500/5 hover:bg-blue-500/10 transition"
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  transition={{ delay: index * 0.1 }}
                  viewport={{ once: true }}
                >
                  <Icon className="w-8 h-8 text-blue-400 mb-4" />
                  <h3 className="text-xl font-semibold mb-2">{feature.title}</h3>
                  <p className="text-gray-400">{feature.description}</p>
                </motion.div>
              );
            })}
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-blue-500/20 py-8 px-6 text-center text-gray-400">
        <p>&copy; 2024 Maritime Vessel Tracking. All rights reserved.</p>
      </footer>
    </div>
  );
}

