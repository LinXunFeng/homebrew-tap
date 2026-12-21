class Xcas < Formula
  desc "Share Xcode compilation results across local builds"
  homepage "https://github.com/LinXunFeng/xcas"
  url "https://github.com/LinXunFeng/xcas/releases/download/v0.4.1/xcas-macos.tar.gz"
  version "0.4.1"
  sha256 "99ddbd45417b386cf0904826cb5eb509afa0491b4c2cb3dc4b5229765cb0819f"

  depends_on macos: :ventura

  def install
    bin.install "xcas"
  end

  test do
    assert_equal "xcas #{version}", shell_output("#{bin}/xcas --version").strip
  end
end
