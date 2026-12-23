---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerFile-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerFile-ctor.html"
source_sha256: 02ee84bd5a1c5152956db1739413a776029ae91e203eba32339bba0506766c47
---

# DownloadHandlerFile Constructor

## Declaration

```csharp
public DownloadHandlerFile(string path);
```

## Declaration

```csharp
public DownloadHandlerFile(string path,
bool append);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to file to be written. |
| append | When true, appends data to the given file instead of overwriting. |

### Description

Creates a new instance and a file on disk where downloaded data will be written to.

Throws an ArgumentException if a file cannot be created.
If a path to a file in a non-existent directory is given, all required directories are created. If a file exists, it will be overwritten, unless in append mode. If a file doesn't exist, it is created regardless of append flag.
