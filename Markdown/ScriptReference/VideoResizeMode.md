---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoResizeMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoResizeMode.html"
source_sha256: 0d73522da691a94de6633b6ca2211d60481e484a85b77d51e8dfdc6d2347bc5a
---

# VideoResizeMode

enumeration

## Declaration

```csharp

```

### Description

How the video clip's images will be resized during transcoding.

When choosing a mode that may result in a change in aspect ratio, use the VideoClipImporter.keepRatio property to control the addition of padding.

### Properties

| Property | Description |
| --- | --- |
| [OriginalSize](VideoResizeMode.OriginalSize.md) | Same width and height as the source. |
| [ThreeQuarterRes](VideoResizeMode.ThreeQuarterRes.md) | 3/4 width and height. |
| [HalfRes](VideoResizeMode.HalfRes.md) | Half width and height. |
| [QuarterRes](VideoResizeMode.QuarterRes.md) | Quarter width and height. |
| [Square1024](VideoResizeMode.Square1024.md) | Fit source in a 1024x1024 rectangle. |
| [Square512](VideoResizeMode.Square512.md) | Fit source in a 512x512 rectangle. |
| [Square256](VideoResizeMode.Square256.md) | Fit source in a 256x256 rectangle. |
| [CustomSize](VideoResizeMode.CustomSize.md) | Resulting size will be driven by VideoClipImporter.customWidth and VideoClipImporter.customHeight. |
