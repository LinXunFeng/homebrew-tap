class Xcas < Formula
  desc "Share Xcode compilation results across local builds"
  homepage "https://github.com/LinXunFeng/xcas"
  url "https://github.com/LinXunFeng/xcas/releases/download/v0.2.0/xcas-macos.tar.gz"
  version "0.2.0"
  sha256 "28cfcf2c04efb3455f1356b32deef241ca7b2a11d96d3f115bf81b1372d83002"

  depends_on macos: :ventura

  def install
    bin.install "xcas"
  end

  test do
    assert_equal "xcas #{version}", shell_output("#{bin}/xcas --version").strip
  end
end
