---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallVoidMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallVoidMethod.html"
source_sha256: 671b63793e9e507d019d61825a002215e44a7d0c0f817969db78d01e5908e49c
---

# [AndroidJNI](AndroidJNI.md).CallVoidMethod

## Declaration

```csharp
public static void CallVoidMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
