---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallCharMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallCharMethodUnsafe.html"
source_sha256: 7317f15ee3f749b5fd91b5af36a0488273b1b6f51079e1917a8d494e1bd12f80
---

# [AndroidJNI](AndroidJNI.md).CallCharMethodUnsafe

## Declaration

```csharp
public static char CallCharMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
