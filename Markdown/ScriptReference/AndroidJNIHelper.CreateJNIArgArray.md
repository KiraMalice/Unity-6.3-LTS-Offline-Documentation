---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNIHelper.CreateJNIArgArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNIHelper.CreateJNIArgArray.html"
source_sha256: 602dbee564cb1cc713cf3b8d524e2c5de28a4c918a1e0d685375196a61fd5136
---

# [AndroidJNIHelper](AndroidJNIHelper.md).CreateJNIArgArray

## Declaration

```csharp
public static jvalue[] CreateJNIArgArray(object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | An array of objects that should be converted to Call parameters. |

### Description

Creates the parameter array to be used as argument list when invoking Java code through CallMethod() in AndroidJNI.
