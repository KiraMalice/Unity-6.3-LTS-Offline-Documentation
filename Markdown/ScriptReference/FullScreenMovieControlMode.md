---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FullScreenMovieControlMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FullScreenMovieControlMode.html"
source_sha256: 79e239b53ccf2fcfb04a3829cf641b4155c794d2a7c6bcb5d917c32f9109f405
---

# FullScreenMovieControlMode

enumeration

## Declaration

```csharp

```

### Description

Describes options for displaying movie playback controls.

**Windows Store Apps**: OS doesn't provide a **Stop** button control because of this Unity will stop a video if **Escape** or **Back Button** is pressed if video is launched with [FullScreenMovieControlMode.Full](FullScreenMovieControlMode.Full.md) or [FullScreenMovieControlMode.Minimal](FullScreenMovieControlMode.Minimal.md) parameters.

### Properties

| Property | Description |
| --- | --- |
| [Full](FullScreenMovieControlMode.Full.md) | Display the standard controls for controlling movie playback. |
| [Minimal](FullScreenMovieControlMode.Minimal.md) | Display minimal set of controls controlling movie playback. |
| [CancelOnInput](FullScreenMovieControlMode.CancelOnInput.md) | Do not display any controls, but cancel movie playback if input occurs. |
| [Hidden](FullScreenMovieControlMode.Hidden.md) | Do not display any controls. |
