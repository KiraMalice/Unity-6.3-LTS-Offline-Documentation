---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallFloatMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallFloatMethodUnsafe.html"
source_sha256: c93754c245021ee73e6945fc3d9514ffedad5bc5b5cfdc930cc64fa4fadd8a3e
---

# [AndroidJNI](AndroidJNI.md).CallFloatMethodUnsafe

## Declaration

```csharp
public static float CallFloatMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
