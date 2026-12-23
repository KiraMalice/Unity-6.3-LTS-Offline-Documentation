---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.IMultipartFormSection-sectionName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.IMultipartFormSection-sectionName.html"
source_sha256: 951ad3d11786e4ca5dcee22680ca30603c9b7db4416de04094bd48b940c36177
---

# [IMultipartFormSection](Networking.IMultipartFormSection.md).sectionName

## Declaration

```csharp
public string sectionName;
```

### Returns

**string**
The section's name, or `null`.

### Description

Returns the name of this section, if any.

Returns the name of this section; this is equivalent to the name of the form field which this section represents. In HTML terms, it is the name attribute on the input element represented by this form section.  
  
If this property returns null, the section is assumed to be unnamed.
