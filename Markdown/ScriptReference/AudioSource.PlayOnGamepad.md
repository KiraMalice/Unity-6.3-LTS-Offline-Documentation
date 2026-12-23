---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.PlayOnGamepad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.PlayOnGamepad.html"
source_sha256: 63d13eff5d7558a8d0134e7d4b3b478ee3e103dc1c263a9d10fb00a433628902
---

# [AudioSource](AudioSource.md).PlayOnGamepad

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool PlayOnGamepad(int slot);
```

### Parameters

| Parameter | Description |
| --- | --- |
| slot | Slot number of the gamepad (0-3). |

### Returns

**bool**
Returns TRUE if enabling audio output through this users controller was successful.

### Description

Enable the audio source to play through a specific gamepad.

Set your current [BuildTarget](BuildTarget.md) to **PS4** or **PS5** to avoid a build error in the Windows Editor.
