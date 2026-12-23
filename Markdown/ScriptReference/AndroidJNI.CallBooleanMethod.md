---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallBooleanMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallBooleanMethod.html"
source_sha256: b80319027beef7d7807d065fa906d9002ac19628399ac7b0433df13ee9665a3e
---

# [AndroidJNI](AndroidJNI.md).CallBooleanMethod

## Declaration

```csharp
public static bool CallBooleanMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
