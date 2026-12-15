require_relative "lib/crawlora/apple-maps/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-apple-maps"
  spec.version = Crawlora::AppleMaps::VERSION
  spec.summary = "Apple Maps API client for Crawlora (19 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Apple Maps API. Access place search and lookup, geocoding, directions, transit, and curated guides. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-apple-maps", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-apple-maps/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
