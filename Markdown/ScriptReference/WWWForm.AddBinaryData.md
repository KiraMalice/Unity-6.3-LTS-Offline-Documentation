---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWWForm.AddBinaryData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWWForm.AddBinaryData.html"
source_sha256: 5881565b43e6b6b7f6ba30bb93824c5fa1710cc7807820c7ea3bf5b32e1dd8b3
---

# [WWWForm](WWWForm.md).AddBinaryData

## Declaration

```csharp
public void AddBinaryData(string fieldName,
byte[] contents,
string fileName = null,
string mimeType = null);
```

### Description

Add binary data to the form.

Use this function to upload files and images to a web server application.
Note that the data is read from the contents of byte array and not from a file.
The fileName parameter is for telling the server what filename to use when saving the uploaded file.  
  
If `mimeType` is not given and first 8 bytes of the data match PNG format header, then the
data is sent with "`image/png`" mimetype. Otherwise it is sent with "`application/octet-stream`"
mimetype.
