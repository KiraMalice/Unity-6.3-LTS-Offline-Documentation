---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-uploadProgress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-uploadProgress.html"
source_sha256: 33b10a0fe8e2f84cfff1a64b7e1f3c7ad3d0c19fbf2578533fb0fdc7885df59d
---

**Method group is Obsolete**

# [WWW](WWW.md).uploadProgress

## Declaration

```csharp
Obsolete 

public float uploadProgress;
```

### Description

How far has the upload progressed (Read Only).

This is a value between zero and one; 0 means nothing is sent yet, 1 means upload
complete.  
  
Since all sending of data to the server is done before receiving data, `uploadProgress` will always be 1.0 when `progress` is larger than 0.
