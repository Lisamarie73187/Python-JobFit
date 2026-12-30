import './Logo.css'

export interface LogoProps {
  name: string
}

export function Logo({ name }: LogoProps) {
  return (
    <span className="logo">
      {name}
      <span className="logo__dot">.</span>
    </span>
  )
}
