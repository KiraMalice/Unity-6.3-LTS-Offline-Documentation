---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler-data.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler-data.html"
source_sha256: 80b852f996dc3dfdd1c853d6f52894c8bcd235c30e0bd991c755caaa50167c4e
---

# [DownloadHandler](Networking.DownloadHandler.md).data

## Declaration

```csharp
public byte[] data;
```

### Description

Returns the raw bytes downloaded from the remote server, or `null`. (Read Only)

This property returns the raw bytes downloaded from the remote server. If no data has yet been received, this property returns `null`.  
  
*Note:* Note: The precise memory allocation behavior of this property changes depending on subclass. See subclass documentation of GetData for further information on exactly how the data property handles memory allocation.
