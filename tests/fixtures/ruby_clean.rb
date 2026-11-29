# Fixture: clean Ruby — the scanner must report ZERO findings here.
require 'open3'
require 'securerandom'
require 'json'

name = params[:name] || 'guest'
User.where("name = ?", name)
User.where(name: name)
User.find_by_sql(["SELECT * FROM users WHERE id = ?", params[:id]])

cmd = params[:cmd] || ''
allowed = %w[resize rotate]
if allowed.include?(cmd)
  puts "action: #{cmd}"
end

system("ls", "-la")
system("ls", cmd)
Open3.capture3("ls", "-la")
`ls -la`
%x[ls -la]

eval("1 + 1")

data = JSON.parse(params[:payload])
doc = YAML.safe_load(params[:yaml])

safe_token = SecureRandom.hex(32)
otp = SecureRandom.random_number(1_000_000)

# a dice roll for the game
dice = rand(1..6)

# system(cmd) is dangerous — a comment naming a sink must stay silent
# params[:id] is validated upstream — a comment naming a source must not taint
