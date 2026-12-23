---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallDoubleMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallDoubleMethod.html"
source_sha256: b98d50d1634a71a2d9e8ea20032fde6ed68747827cb5dcef3146a37bada2690d
---

# [AndroidJNI](AndroidJNI.md).CallDoubleMethod

## Declaration

```csharp
public static double CallDoubleMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
