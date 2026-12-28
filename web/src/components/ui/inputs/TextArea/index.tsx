import './TextArea.css'

export interface TextAreaProps {
  label: string
  value: string
  onChange: (value: string) => void
  placeholder?: string
  rows?: number
  maxLength?: number
  disabled?: boolean
}

export function TextArea({
  label,
  value,
  onChange,
  placeholder,
  rows = 8,
  maxLength,
  disabled = false,
}: TextAreaProps) {
  return (
    <label className="field">
      <span className="field__label">{label}</span>
      <textarea
        className="textarea"
        value={value}
        onChange={(event) => onChange(event.target.value)}
        placeholder={placeholder}
        rows={rows}
        maxLength={maxLength}
        disabled={disabled}
      />
    </label>
  )
}
