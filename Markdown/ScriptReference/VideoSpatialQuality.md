---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoSpatialQuality.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoSpatialQuality.html"
source_sha256: b5631e33a1878f2d7ecdbd87f85539023d12a97d0af27dc81bffc25d500bc8c9
---

# VideoSpatialQuality

enumeration

## Declaration

```csharp

```

### Description

Controls the imported clip's internal resize to save space at the cost of blurrier images.

The resulting clip will still store its original size but the encoded images will use smaller images.
This provides an alternative way of reducing the bitrate without introducing codec artifacts.

### Properties

| Property | Description |
| --- | --- |
| [LowSpatialQuality](VideoSpatialQuality.LowSpatialQuality.md) | Scales width and height by 1/2. |
| [MediumSpatialQuality](VideoSpatialQuality.MediumSpatialQuality.md) | Scales width and height by 3/4. |
| [HighSpatialQuality](VideoSpatialQuality.HighSpatialQuality.md) | No resize performed. |
