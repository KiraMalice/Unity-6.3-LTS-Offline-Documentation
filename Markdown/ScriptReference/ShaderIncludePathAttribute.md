---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderIncludePathAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderIncludePathAttribute.html"
source_sha256: f9ec29c97a6a5fd3ff972f87e7789f8239f70591f3087ff344545c4161db12c1
---

**Removed**

# ShaderIncludePathAttribute

class in
UnityEditor

## Declaration

```csharp
Obsolete
```

### Description

This attribute is no longer supported.

Shader libraries in arbitrary locations are no longer supported. Your shader files must be located under the Assets folder or in a package. To include shader headers from packages, use the following syntax in the shader code:  
`#include "Packages/<package name>/<path to your header file>"`
