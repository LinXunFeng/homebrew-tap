class Xcas < Formula
  desc "Share Xcode compilation results across local builds"
  homepage "https://github.com/LinXunFeng/xcas"
  url "https://github.com/LinXunFeng/xcas/releases/download/v0.4.0/xcas-macos.tar.gz"
  version "0.4.0"
  sha256 "d9fe005af592a6704d901f033b5576eab71908d014413c70047af6bd7c639ac4"

  depends_on macos: :ventura

  def install
    bin.install "xcas"
  end

  test do
    assert_equal "xcas #{version}", shell_output("#{bin}/xcas --version").strip
  end
end
