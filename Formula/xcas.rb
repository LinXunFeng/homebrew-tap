class Xcas < Formula
  desc "Share Xcode compilation results across local builds"
  homepage "https://github.com/LinXunFeng/xcas"
  url "https://github.com/LinXunFeng/xcas/releases/download/v0.3.0/xcas-macos.tar.gz"
  version "0.3.0"
  sha256 "af8b220143072aaf0940adc4431d3c9dafacbe34df55d06222eee8105f4058fc"

  depends_on macos: :ventura

  def install
    bin.install "xcas"
  end

  test do
    assert_equal "xcas #{version}", shell_output("#{bin}/xcas --version").strip
  end
end
