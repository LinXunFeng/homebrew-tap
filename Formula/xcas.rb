class Xcas < Formula
  desc "Share Xcode compilation results across local builds"
  homepage "https://github.com/LinXunFeng/xcas"
  url "https://github.com/LinXunFeng/xcas/releases/download/v0.1.0/xcas-macos.tar.gz"
  version "0.1.0"
  sha256 "50b1c1b816d6eb056f3c7b64babf4a558a99ab3e75a3ae2ede97558059a8f330"

  depends_on macos: :ventura

  def install
    bin.install "xcas"
  end

  test do
    assert_equal "xcas #{version}", shell_output("#{bin}/xcas --version").strip
  end
end
