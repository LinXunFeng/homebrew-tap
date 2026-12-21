class Xcas < Formula
  desc "Share Xcode compilation results across local builds"
  homepage "https://github.com/LinXunFeng/xcas"
  url "https://github.com/LinXunFeng/xcas/releases/download/v0.5.0/xcas-macos.tar.gz"
  version "0.5.0"
  sha256 "d1625261ed823fa7a7db0554d5a3822a813743e1a26828dc7739bbb29f144322"

  depends_on macos: :ventura

  def install
    bin.install "xcas"
  end

  test do
    assert_equal "xcas #{version}", shell_output("#{bin}/xcas --version").strip
  end
end
