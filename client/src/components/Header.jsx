export default function Header({ onNewChat, onLogout }) {
  return (
    <header className="bg-white border-b border-sage-100 px-4 py-3 flex items-center justify-between shadow-sm">
      <div className="flex items-center gap-2">
        <span className="text-2xl">🌿</span>
        <div>
          <h1 className="font-semibold text-sage-800 text-sm leading-tight">Mental Health Support</h1>
          <p className="text-xs text-sage-500">A safe space to talk</p>
        </div>
      </div>

      <div className="flex items-center gap-2">
        <button
          onClick={onNewChat}
          className="text-xs text-sage-600 hover:text-sage-800 border border-sage-200 hover:border-sage-400 rounded-lg px-3 py-1.5 transition-colors"
        >
          + New Chat
        </button>
        <button
          onClick={onLogout}
          className="text-xs text-gray-400 hover:text-gray-600 transition-colors px-2 py-1.5"
        >
          Sign out
        </button>
      </div>
    </header>
  );
}
