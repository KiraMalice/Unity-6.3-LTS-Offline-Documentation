---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-text.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-text.html"
source_sha256: bf8c8ca2586e8dc45d8844b831db95e86dc5e2e720e0c9019c581c9f3c938a59
---

**Method group is Obsolete**

# [WWW](WWW.md).text

## Declaration

```csharp
Obsolete 

public string text;
```

### Description

Returns the contents of the fetched web page as a string (Read Only).

If the object has not finished downloading the data, it will return an empty string.
Use isDone or `yield` to see if the data is available.  
  
This function expects the web page contents in UTF-8 or ASCII character set. The returned
string might be not correct for other characters or binary data. Use bytes property to
get raw byte array in these cases.  
  
Additional resources: bytes property.
