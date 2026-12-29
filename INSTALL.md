# Install explainer-video

These steps are for the AI agent doing the installation. The person only has to ask for it. Reply in their language.

## 1. Download the package

Choose the package for this computer: `windows-x86_64`, `linux-x86_64`, `linux-arm64`, `macos-arm64` (Apple silicon) or `macos-x86_64` (Intel). Work in a new temporary folder.

Linux and macOS:

```sh
system=linux-x86_64
base=https://github.com/FramaLuna/explainer-video/releases/latest/download
cd "$(mktemp -d)"
curl -fsSLO "$base/SHA256SUMS"
file=$(grep -o "explainer-video-[0-9.]*-$system.tar.gz" SHA256SUMS)
curl -fLO "$base/$file"
sum="sha256sum"; [ "$(uname)" = Darwin ] && sum="shasum -a 256"
grep "$file" SHA256SUMS | $sum -c - && tar xzf "$file"
pwd
```

Windows PowerShell:

```powershell
$base = "https://github.com/FramaLuna/explainer-video/releases/latest/download"
$work = Join-Path $env:TEMP "explainer-video-$(Get-Random)"
New-Item -ItemType Directory $work | Out-Null
Set-Location $work
$ProgressPreference = "SilentlyContinue"
Invoke-WebRequest "$base/SHA256SUMS" -OutFile SHA256SUMS -UseBasicParsing
$line = (Select-String "windows-x86_64.zip" SHA256SUMS).Line
$hash, $file = $line -split "\s+\*?", 2
Invoke-WebRequest "$base/$file" -OutFile $file -UseBasicParsing
if ((Get-FileHash $file).Hash -ne $hash) { throw "The checksum does not match" }
Expand-Archive $file .
$work
```

Stop if the checksum does not match. The result is a folder named `explainer-video`.

## 2. Put it in your skills folder

Use the skills folder of the agent you are running in:

- Claude Code: `~/.claude/skills/`, or `skills/` inside `$CLAUDE_CONFIG_DIR` if that variable is set.
- Codex: `~/.codex/skills/`, or `skills/` inside `$CODEX_HOME` if that variable is set.
- Another agent: the folder it reads skills from.

If `explainer-video` is already installed, move the old copy outside the skills folder before replacing it with the new one.

From the temporary folder of step 1, for Claude Code on Linux and macOS:

```sh
mkdir -p ~/.claude/skills && mv explainer-video ~/.claude/skills/
```

In PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Move-Item explainer-video "$HOME\.claude\skills\"
```

## 3. Test it and download the voice

Run these from the installed folder. The executable is `video.exe` on Windows and `./video` elsewhere.

```sh
./video -version
./video -library ship
./video -get-voice
```

The last command downloads the voice once, about 400 MB, to `~/.cache/supertonic3`. Tell the person before starting it.

If macOS blocks the executable, explain that it is unsigned and let the person decide whether to allow it in Privacy & Security.

## 4. Optional extras

Do not install these unless the person agrees.

- **Formulas** need LaTeX: [MiKTeX](https://miktex.org/download) on Windows, `brew install --cask mactex-no-gui` on macOS, `sudo apt install texlive-latex-extra dvisvgm` on Debian or Ubuntu.
- **3D drawings on Linux** need a Vulkan driver. Without a graphics card, use `sudo apt install mesa-vulkan-drivers`.

## 5. Finish

Read `SKILL.md` in the installed folder, so you can use the skill right away. Other sessions may need a restart to list it. Tell the person it is ready and suggest a first question about something they are working on, such as “Show me in a video how this part of my project works.”
