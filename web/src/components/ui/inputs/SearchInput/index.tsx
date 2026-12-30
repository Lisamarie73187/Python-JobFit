import { Icon } from '../../icons/Icon'
import '../hiddenLabel.css'
import './SearchInput.css'

export interface SearchInputProps {
  label: string
  value: string
  onChange: (value: string) => void
  placeholder?: string
}

export function SearchInput({ label, value, onChange, placeholder }: SearchInputProps) {
  return (
    <label className="search-input">
      <span className="hidden-label">{label}</span>
      <Icon name="search" />
      <input
        className="search-input__field"
        type="search"
        value={value}
        onChange={(event) => onChange(event.target.value)}
        placeholder={placeholder}
      />
    </label>
  )
}
