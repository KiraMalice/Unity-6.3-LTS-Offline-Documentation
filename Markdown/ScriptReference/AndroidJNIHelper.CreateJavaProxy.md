---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNIHelper.CreateJavaProxy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNIHelper.CreateJavaProxy.html"
source_sha256: 58c9c713d6d382ae1515c8c0a3ad9606a6a1d3f5e7058fe0598b72151e95e1ff
---

# [AndroidJNIHelper](AndroidJNIHelper.md).CreateJavaProxy

## Declaration

```csharp
public static IntPtr CreateJavaProxy(AndroidJavaProxy proxy);
```

### Parameters

| Parameter | Description |
| --- | --- |
| proxy | An implementatinon of a java interface in c#. |

### Description

Creates a java proxy object which connects to the supplied proxy implementation.

Additional resources: [AndroidJavaProxy](AndroidJavaProxy.md).
