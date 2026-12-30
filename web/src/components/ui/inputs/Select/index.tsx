import { Icon } from '../../icons/Icon'
import '../hiddenLabel.css'
import './Select.css'

export interface SelectOption<T extends string> {
  value: T
  label: string
}

export interface SelectProps<T extends string> {
  label: string
  value: T
  options: SelectOption<T>[]
  onChange: (value: T) => void
}

export function Select<T extends string>({ label, value, options, onChange }: SelectProps<T>) {
  function handleChange(next: string): void {
    const match = options.find((option) => option.value === next)
    if (match) onChange(match.value)
  }

  return (
    <label className="select">
      <span className="hidden-label">{label}</span>
      <select
        className="select__field"
        value={value}
        onChange={(event) => handleChange(event.target.value)}
      >
        {options.map((option) => (
          <option key={option.value} value={option.value}>
            {option.label}
          </option>
        ))}
      </select>
      <Icon name="chevronDown" size="sm" />
    </label>
  )
}
