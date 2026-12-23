---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.MediaEncoder-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.MediaEncoder-ctor.html"
source_sha256: eb54c1a0029b685b3db20b03702d1a5ea9eb69a3089b1ba2705d8597336017e4
---

# MediaEncoder Constructor

## Declaration

```csharp
public MediaEncoder(string filePath,
Media.VideoTrackAttributes videoAttrs,
AudioTrackAttributes[] audioAttrs);
```

## Declaration

```csharp
public MediaEncoder(string filePath,
Media.VideoTrackEncoderAttributes videoAttrs,
AudioTrackAttributes[] audioAttrs);
```

## Declaration

```csharp
public MediaEncoder(string filePath,
Media.VideoTrackAttributes videoAttrs,
Media.AudioTrackAttributes audioAttrs);
```

## Declaration

```csharp
public MediaEncoder(string filePath,
Media.VideoTrackEncoderAttributes videoAttrs,
Media.AudioTrackAttributes audioAttrs);
```

## Declaration

```csharp
public MediaEncoder(string filePath,
Media.VideoTrackAttributes videoAttrs);
```

## Declaration

```csharp
public MediaEncoder(string filePath,
Media.VideoTrackEncoderAttributes videoAttrs);
```

## Declaration

```csharp
public MediaEncoder(string filePath,
AudioTrackAttributes[] audioAttrs);
```

## Declaration

```csharp
public MediaEncoder(string filePath,
Media.AudioTrackAttributes audioAttrs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| filePath | Path fo the media file to be written. |
| videoAttrs | Attributes for the file's video track, if any. |
| audioAttrs | Attributes for the file's audio tracks, if any. |

### Description

Create a new encoder with various track arrangements.

Throws exceptions when an error is encountered either with the format description or the creation of the file.
