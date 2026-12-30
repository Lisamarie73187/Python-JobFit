import { classNames } from '@/utils/classNames'
import '../hiddenLabel.css'
import './TextArea.css'

export interface TextAreaProps {
  label: string
  value: string
  onChange: (value: string) => void
  placeholder?: string
  rows?: number
  maxLength?: number
  disabled?: boolean
  hideLabel?: boolean
}

export function TextArea({
  label,
  value,
  onChange,
  placeholder,
  rows = 8,
  maxLength,
  disabled = false,
  hideLabel = false,
}: TextAreaProps) {
  const labelClassName = classNames('field__label', hideLabel && 'hidden-label')
  return (
    <label className="field">
      <span className={labelClassName}>{label}</span>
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
