---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-progress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-progress.html"
source_sha256: 2a0ffc17de92c4c46ddaf2d4ad4ab78359d60c1dc12ef98add74b9572d36f48b
---

**Method group is Obsolete**

# [WWW](WWW.md).progress

## Declaration

```csharp
Obsolete 

public float progress;
```

### Description

How far has the download progressed (Read Only).

This is a value between zero and one; 0 means nothing is downloaded, 1 means download
complete.  
  
`progress` will remain at 0.0 while sending the request to the server. For monitoring
progress when uploading files to a web server, see WWW.uploadProgress.
