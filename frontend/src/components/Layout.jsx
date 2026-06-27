import Navbar from './Navbar'
import ChatWidget from './ChatWidget'

export default function Layout({ children }) {
  return (
    <>
      <Navbar />
      <main>{children}</main>
      <ChatWidget />
    </>
  )
}