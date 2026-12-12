import re

with open('public/mini_EduTalent.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update buttons text color
old_buttons = r'<div className="flex justify-between items-center mb-6 no-print">\s*<button onClick=\{onBack\} className="text-white hover:text-yellow-400 flex items-center gap-1 font-semibold drop-shadow-md"><Icons\.ArrowLeft size=\{18\} \/> Menu Utama</button>\s*<div className="flex gap-2">\s*<button onClick=\{\(\) => setShowFeedbackModal\(true\)\} className="bg-white/20 hover:bg-white/40 text-white px-4 py-2 rounded-lg font-bold flex items-center gap-2 shadow-lg backdrop-blur transition-all"><Icons\.MessageSquare size=\{18\} \/> Review</button>'
new_buttons = r'''<div className="flex justify-between items-center mb-6 no-print">
                              <button onClick={onBack} className="text-blue-900 hover:text-blue-700 flex items-center gap-1 font-semibold"><Icons.ArrowLeft size={18} /> Menu Utama</button>
                              <div className="flex gap-2">
                                  <button onClick={() => setShowFeedbackModal(true)} className="bg-white hover:bg-blue-50 text-blue-800 px-4 py-2 rounded-lg font-bold flex items-center gap-2 shadow-sm transition-all border border-blue-200"><Icons.MessageSquare size={18} /> Review</button>'''
content = re.sub(old_buttons, new_buttons, content)

# 2. Add percentage to PETA KEKUATAN MINAT
old_chart = r'<div><h3 className="font-bold text-gray-800 mb-3 text-sm uppercase">Peta Kekuatan Minat</h3><div className="space-y-2">\{riasecScores\.map\(\(s\) => \(<div key=\{s\.k\} className="flex items-center gap-3 text-xs"><span className="w-6 font-bold text-gray-600">\{s\.k\}</span><div className="flex-1 bg-gray-200 h-3 rounded-full overflow-hidden print:border print:bg-white"><div className={`h-full bg-red-800 print:bg-gray-800`} style=\{\{ width: `\$\{s\.v \* 100\}%`, minWidth: '"'"'5px'"'"' \}\}></div></div></div>\)\)\}</div></div>'
old_chart_2 = r'<div><h3 className="font-bold text-gray-800 mb-3 text-sm uppercase">Peta Kekuatan Minat</h3><div className="space-y-2">\{riasecScores\.map\(\(s\) => \(<div key=\{s\.k\} className="flex items-center gap-3 text-xs"><span className="w-6 font-bold text-gray-600">\{s\.k\}</span><div className="flex-1 bg-gray-200 h-3 rounded-full overflow-hidden print:border print:bg-white"><div className={`h-full bg-red-800 print:bg-gray-800`} style=\{\{ width: `\$\{s\.v \* 100\}%`, minWidth: ' + "'" + '5px' + "'" + r' \}\}></div></div></div>\)\)\}</div></div>'

new_chart = r'''<div><h3 className="font-bold text-gray-800 mb-3 text-sm uppercase">Peta Kekuatan Minat</h3><div className="space-y-2">{riasecScores.map((s) => (<div key={s.k} className="flex items-center gap-3 text-xs"><span className="w-4 font-bold text-gray-600">{s.k}</span><div className="flex-1 bg-gray-200 h-3 rounded-full overflow-hidden print:border print:bg-white"><div className={`h-full bg-red-800 print:bg-gray-800`} style={{ width: `${s.v * 100}%`, minWidth: '5px' }}></div></div><span className="w-10 font-bold text-gray-700 text-right">{(s.v * 100).toFixed(0)}%</span></div>))}</div></div>'''

content = re.sub(old_chart_2, new_chart, content)


with open('public/mini_EduTalent.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Python replace done!")
