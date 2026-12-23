---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.PlayDelayed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.PlayDelayed.html"
source_sha256: f0e83d93db231346f2d3a0c102c1b6389728ec3e0197f4bf1bd77b034c3188b4
---

# [AudioSource](AudioSource.md).PlayDelayed

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public void PlayDelayed(float delay);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delay | Delay time specified in seconds. |

### Description

Plays the [clip](AudioSource-clip.md) with a delay specified in seconds. Users are advised to use this function instead of the old Play(delay) function that took a delay specified in samples relative to a reference rate of 44.1 kHz as an argument.

**Note:** This function replaces the Play(delay) function when called with the delay-argument. In that function the delay had to be specified as samples relative to a reference rate of 44100. This is inconvenient when the engine is running on a different sample rate and the source sound has an even different rate. Working with delays specified in seconds makes this independent of these.
