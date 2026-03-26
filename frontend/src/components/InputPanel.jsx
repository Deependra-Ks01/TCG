import { useRef, useState } from 'react'
import Editor from '@monaco-editor/react'
import Card from './Card'
import Button from './Button'

const typeOptions = [
  { id: 'code', label: 'Code' },
  { id: 'api', label: 'API Endpoint' },
  { id: 'story', label: 'User Story' },
]

const PLACEHOLDERS = {
  code: '# Paste your code here or upload a file\ndef example():\n    pass\n',
  api: 'GET https://api.example.com/users/{id}',
  story:
    'As a user, I want to reset my password so I can regain access to my account.',
}

export default function InputPanel({ onGenerate, loading }) {
  const [type, setType] = useState('code')
  const [mode, setMode] = useState('black_box')
  const [code, setCode] = useState('')
  const fileInputRef = useRef(null)

  function handleTypeChange(newType) {
    setType(newType)
    setCode('')
  }

  function handleFileUpload(e) {
    const file = e.target.files?.[0]
    if (!file) return
    const reader = new FileReader()
    reader.onload = (evt) => {
      setCode(evt.target.result || '')
    }
    reader.readAsText(file)
    e.target.value = ''
  }

  function handleClear() {
    setCode('')
  }

  const editorLang =
    type === 'code' ? 'python' : type === 'api' ? 'markdown' : 'markdown'

  return (
    <Card
      title="Input"
      subtitle="Choose the source, pick the test mode, then generate."
      right={
        <div className="inline-flex rounded-2xl border border-[var(--border)] bg-[var(--panel-muted)] p-1">
          <button
            className={`menu-chip ${mode === 'black_box' ? 'menu-chip--active' : ''}`}
            onClick={() => setMode('black_box')}
            type="button"
          >
            Black Box
          </button>
          <button
            className={`menu-chip ${mode === 'white_box' ? 'menu-chip--active' : ''}`}
            onClick={() => setMode('white_box')}
            type="button"
          >
            White Box
          </button>
        </div>
      }
    >
      <div className="grid gap-3 md:grid-cols-3">
        {typeOptions.map((t) => (
          <button
            key={t.id}
            type="button"
            onClick={() => handleTypeChange(t.id)}
            className={`menu-choice ${type === t.id ? 'menu-choice--active' : ''}`}
          >
            {t.label}
          </button>
        ))}
      </div>

      <div className="mt-4 flex flex-wrap items-center gap-2">
        <input
          ref={fileInputRef}
          type="file"
          accept=".py,.js,.ts,.jsx,.tsx,.java,.c,.cpp,.go,.rs,.rb,.txt,.json,.yaml,.yml,.md"
          onChange={handleFileUpload}
          className="hidden"
        />
        <Button variant="soft" type="button" onClick={() => fileInputRef.current?.click()}>
          Upload file
        </Button>
        <Button variant="ghost" type="button" onClick={handleClear}>
          Clear
        </Button>
        <span className="ml-auto text-xs text-[var(--muted)]">
          {code.length > 0 ? `${code.split('\n').length} lines` : 'Editor is empty'}
        </span>
      </div>

      <div className="mt-4 overflow-hidden rounded-3xl border border-[var(--border)] bg-[var(--panel)]">
        <Editor
          height="360px"
          language={editorLang}
          value={code}
          onChange={(v) => setCode(v ?? '')}
          theme="light"
          options={{
            minimap: { enabled: false },
            fontSize: 13,
            scrollBeyondLastLine: false,
            wordWrap: 'on',
            placeholder: PLACEHOLDERS[type],
          }}
        />
      </div>

      <div className="mt-4 flex flex-col gap-3 border-t border-[var(--border)] pt-4 sm:flex-row sm:items-center sm:justify-between">
        <div className="text-sm text-[var(--muted)]">
          Output frameworks: <span className="font-medium text-[var(--text)]">Pytest</span>,{' '}
          <span className="font-medium text-[var(--text)]">JUnit</span>,{' '}
          <span className="font-medium text-[var(--text)]">Jest</span>
        </div>
        <Button
          onClick={() => onGenerate(code, type, mode)}
          disabled={loading || code.trim().length === 0}
        >
          {loading ? 'Generating…' : 'Generate tests'}
        </Button>
      </div>
    </Card>
  )
}
