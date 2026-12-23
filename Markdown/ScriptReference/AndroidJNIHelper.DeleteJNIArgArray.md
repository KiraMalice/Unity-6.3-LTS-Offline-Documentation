---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNIHelper.DeleteJNIArgArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNIHelper.DeleteJNIArgArray.html"
source_sha256: b92acf5a43f83a07176c2fa4553e65c9b5e5293a2f9911d327d25e848c21d3b9
---

# [AndroidJNIHelper](AndroidJNIHelper.md).DeleteJNIArgArray

## Declaration

```csharp
public static void DeleteJNIArgArray(object[] args,
jvalue[] jniArgs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | The array of arguments used as a parameter to CreateJNIArgArray(). |
| jniArgs | The array returned by CreateJNIArgArray(). |

### Description

Deletes any local jni references previously allocated by CreateJNIArgArray().
