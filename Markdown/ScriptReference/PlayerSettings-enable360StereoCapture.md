---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-enable360StereoCapture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-enable360StereoCapture.html"
source_sha256: 5a3ccd6ae8ed5d4df2370a3f3c2fc6983f4cd8dd9e4505a520c318563c4da9b3
---

# [PlayerSettings](PlayerSettings.md).enable360StereoCapture

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool enable360StereoCapture;
```

### Description

Enable 360 Stereo Capture support on the current build target.

When enabled, the standalone player includes shader variants with 360 stereo capture support (currently only on Windows/OSX). The 360 stereo capture shader variants are not included in the standalone player without this flag enabled. Since the additional shader code increases shader compile time and memory, only enable this feature in projects that do 360 stereo capture.
