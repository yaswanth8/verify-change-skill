const name = process.argv[2] || 'world'
const loud = process.argv.includes('--loud')
const msg = `Hello, ${name}`
console.log(loud ? msg.toUpperCase( : msg)
