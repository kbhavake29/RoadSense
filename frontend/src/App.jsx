import React, { useState, useEffect } from 'react';
import { MapPin, AlertTriangle, CheckCircle, Construction, Activity, TrendingUp, Users, Navigation } from 'lucide-react';
import { apiService } from './services/api';

const App = () => {
  const [activeView, setActiveView] = useState('dashboard');
  const [realtimeData, setRealtimeData] = useState([]);
  const [stats, setStats] = useState(null);
  const [isConnected, setIsConnected] = useState(false);
  const [loading, setLoading] = useState(true);

  // Fetch initial data
  useEffect(() => {
    const fetchData = async () => {
      try {
        const statsData = await apiService.getStats();
        setStats(statsData);
        setLoading(false);
      } catch (error) {
        console.error('Error fetching data:', error);
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  // WebSocket connection for real-time updates
  useEffect(() => {
    const ws = apiService.connectWebSocket((data) => {
      setRealtimeData(prev => [data, ...prev].slice(0, 50));
    });

    ws.onopen = () => setIsConnected(true);
    ws.onclose = () => setIsConnected(false);
    ws.onerror = () => setIsConnected(false);

    return () => {
      if (ws.readyState === WebSocket.OPEN) {
        ws.close();
      }
    };
  }, []);

  const getConditionColor = (condition) => {
    const colors = {
      'Smooth': 'bg-green-500',
      'Rough': 'bg-yellow-500',
      'Pothole': 'bg-red-500',
      'Speed Bump': 'bg-blue-500',
      'Construction': 'bg-orange-500'
    };
    return colors[condition] || 'bg-gray-500';
  };

  const getConditionIcon = (condition) => {
    switch(condition) {
      case 'Smooth': return <CheckCircle className="w-5 h-5" />;
      case 'Pothole': return <AlertTriangle className="w-5 h-5" />;
      case 'Construction': return <Construction className="w-5 h-5" />;
      default: return <Activity className="w-5 h-5" />;
    }
  };

  const StatCard = ({ title, value, icon, color, trend }) => (
    <div className="card">
      <div className="flex items-center justify-between mb-4">
        <div className={`p-3 rounded-full ${color} bg-opacity-10`}>
          <div className={`${color.replace('bg-', 'text-')}`}>{icon}</div>
        </div>
        {trend && (
          <div className="flex items-center text-green-600 text-sm">
            <TrendingUp className="w-4 h-4 mr-1" />
            {trend}%
          </div>
        )}
      </div>
      <h3 className="text-gray-600 text-sm font-medium">{title}</h3>
      <p className="text-3xl font-bold text-gray-900 mt-2">{value}</p>
    </div>
  );

  const DashboardView = () => (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard 
          title="Total Reports" 
          value={stats?.totalReports || "1,949"}
          icon={<MapPin className="w-6 h-6" />}
          color="bg-blue-500"
          trend="+12"
        />
        <StatCard 
          title="Critical Issues" 
          value={stats?.criticalIssues || "89"}
          icon={<AlertTriangle className="w-6 h-6" />}
          color="bg-red-500"
          trend="+5"
        />
        <StatCard 
          title="Active Users" 
          value={stats?.activeUsers || "3,247"}
          icon={<Users className="w-6 h-6" />}
          color="bg-green-500"
          trend="+23"
        />
        <StatCard 
          title="Avg Response Time" 
          value={stats?.avgResponseTime || "2.4h"}
          icon={<Activity className="w-6 h-6" />}
          color="bg-purple-500"
          trend="-8"
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 card">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-xl font-bold text-gray-900">Real-time Road Conditions</h2>
            <div className="flex items-center space-x-2">
              <div className={`w-3 h-3 rounded-full ${isConnected ? 'bg-green-500' : 'bg-red-500'} animate-pulse`}></div>
              <span className="text-sm text-gray-600">{isConnected ? 'Live' : 'Disconnected'}</span>
            </div>
          </div>
          
          <div className="space-y-3 max-h-96 overflow-y-auto">
            {realtimeData.length === 0 ? (
              <div className="text-center py-8 text-gray-500">
                <Activity className="w-12 h-12 mx-auto mb-2 opacity-50" />
                <p>Waiting for real-time data...</p>
              </div>
            ) : (
              realtimeData.map((data, index) => (
                <div key={index} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors">
                  <div className="flex items-center space-x-4">
                    <div className={`p-2 rounded-full ${getConditionColor(data.condition)}`}>
                      {getConditionIcon(data.condition)}
                    </div>
                    <div>
                      <p className="font-semibold text-gray-900">{data.condition}</p>
                      <div className="flex items-center space-x-2 text-sm text-gray-600">
                        <Navigation className="w-3 h-3" />
                        <span>{data.location?.lat}, {data.location?.lng}</span>
                      </div>
                    </div>
                  </div>
                  <div className="text-right">
                    <p className="text-sm text-gray-600">{data.timestamp}</p>
                    <p className="text-xs text-gray-500">{data.speed} mph</p>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>

        <div className="card">
          <h2 className="text-xl font-bold text-gray-900 mb-6">Condition Breakdown</h2>
          <div className="space-y-4">
            {stats?.conditionBreakdown && Object.entries(stats.conditionBreakdown).map(([key, value]) => {
              const condition = key.charAt(0).toUpperCase() + key.slice(1);
              const total = Object.values(stats.conditionBreakdown).reduce((a, b) => a + b, 0);
              const percentage = ((value / total) * 100).toFixed(1);
              
              return (
                <div key={key}>
                  <div className="flex justify-between items-center mb-2">
                    <span className="text-sm font-medium text-gray-700">{condition}</span>
                    <span className="text-sm text-gray-600">{value}</span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-2">
                    <div 
                      className={`h-2 rounded-full ${getConditionColor(condition)}`}
                      style={{ width: `${percentage}%` }}
                    ></div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </div>
  );

  const MapView = () => (
    <div className="card h-full">
      <h2 className="text-xl font-bold text-gray-900 mb-4">Road Condition Map</h2>
      <div className="bg-gradient-to-br from-blue-100 to-green-100 rounded-lg h-96 flex items-center justify-center">
        <div className="text-center">
          <MapPin className="w-16 h-16 text-blue-500 mx-auto mb-4" />
          <p className="text-gray-600">Interactive map view</p>
          <p className="text-sm text-gray-500 mt-2">Integrate with Google Maps or Mapbox API</p>
        </div>
      </div>
    </div>
  );

  const AnalyticsView = () => (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="card">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Weekly Trends</h2>
          <div className="h-64 bg-gradient-to-t from-blue-50 to-transparent rounded flex items-end justify-around p-4">
            {[65, 80, 55, 90, 75, 85, 70].map((height, i) => (
              <div key={i} className="flex flex-col items-center">
                <div 
                  className="w-12 bg-blue-500 rounded-t transition-all hover:bg-blue-600"
                  style={{ height: `${height}%` }}
                ></div>
                <span className="text-xs text-gray-600 mt-2">
                  {['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'][i]}
                </span>
              </div>
            ))}
          </div>
        </div>

        <div className="card">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Severity Distribution</h2>
          <div className="space-y-3">
            {[
              { label: 'Critical', value: 89, color: 'bg-red-500' },
              { label: 'High', value: 234, color: 'bg-orange-500' },
              { label: 'Medium', value: 567, color: 'bg-yellow-500' },
              { label: 'Low', value: 1059, color: 'bg-green-500' }
            ].map(item => (
              <div key={item.label}>
                <div className="flex justify-between mb-1">
                  <span className="text-sm font-medium">{item.label}</span>
                  <span className="text-sm text-gray-600">{item.value}</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-3">
                  <div 
                    className={`h-3 rounded-full ${item.color}`}
                    style={{ width: `${(item.value / 1949) * 100}%` }}
                  ></div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-100 flex items-center justify-center">
        <div className="text-center">
          <Activity className="w-12 h-12 text-blue-500 mx-auto mb-4 animate-spin" />
          <p className="text-gray-600">Loading RoadSense...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center space-x-3">
              <div className="bg-blue-500 p-2 rounded-lg">
                <Navigation className="w-6 h-6 text-white" />
              </div>
              <span className="text-2xl font-bold text-gray-900">RoadSense AI</span>
            </div>
            
            <div className="flex space-x-2">
              {['dashboard', 'map', 'analytics'].map((view) => (
                <button
                  key={view}
                  onClick={() => setActiveView(view)}
                  className={`px-4 py-2 rounded-lg font-medium transition-colors ${
                    activeView === view
                      ? 'bg-blue-500 text-white'
                      : 'text-gray-600 hover:bg-gray-100'
                  }`}
                >
                  {view.charAt(0).toUpperCase() + view.slice(1)}
                </button>
              ))}
            </div>

            <div className="flex items-center space-x-4">
              <button className="p-2 rounded-lg hover:bg-gray-100 transition-colors">
                <Activity className="w-5 h-5 text-gray-600" />
              </button>
              <div className="w-8 h-8 bg-blue-500 rounded-full flex items-center justify-center">
                <span className="text-white font-semibold text-sm">KB</span>
              </div>
            </div>
          </div>
        </div>
      </nav>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {activeView === 'dashboard' && <DashboardView />}
        {activeView === 'map' && <MapView />}
        {activeView === 'analytics' && <AnalyticsView />}
      </main>
    </div>
  );
};

export default App;