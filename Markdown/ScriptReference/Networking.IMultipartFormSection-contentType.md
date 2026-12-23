---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.IMultipartFormSection-contentType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.IMultipartFormSection-contentType.html"
source_sha256: d2c0f71d06fc79b38ae7366e7ff50fa2e71b3ed57350cc57e9dedb5881ca9516
---

# [IMultipartFormSection](Networking.IMultipartFormSection.md).contentType

## Declaration

```csharp
public string contentType;
```

### Returns

**string**
The value to use in the `Content-Type` header, or `null`.

### Description

Returns the value to use in the `Content-Type` header for this form section.

If this property returns a non-null, non-empty string, then the returned string will be set as the `Content-Type` of this form section.  
  
If this property returns null or an empty string, then the `Content-Type` header will be omitted from this form section. How the server will handle this data is left up to the individual server.
