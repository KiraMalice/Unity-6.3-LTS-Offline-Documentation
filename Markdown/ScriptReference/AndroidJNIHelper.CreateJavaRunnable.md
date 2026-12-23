---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNIHelper.CreateJavaRunnable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNIHelper.CreateJavaRunnable.html"
source_sha256: 03e90c3508e569e8051dc382626c81a5492db9b65164b910a6dac23ca8ff5b2c
---

# [AndroidJNIHelper](AndroidJNIHelper.md).CreateJavaRunnable

## Declaration

```csharp
public static IntPtr CreateJavaRunnable(AndroidJavaRunnable jrunnable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| runnable | A delegate representing the java.lang.Runnable. |

### Description

Creates a UnityJavaRunnable object (implements java.lang.Runnable).

Additional resources: [AndroidJavaRunnable](AndroidJavaRunnable.md).
