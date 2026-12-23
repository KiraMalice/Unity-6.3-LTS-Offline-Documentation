---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallIntMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallIntMethod.html"
source_sha256: f7c86eb50e94523601d049e6e39dc87d7908b97548db864b69bcd7606b3c1662
---

# [AndroidJNI](AndroidJNI.md).CallIntMethod

## Declaration

```csharp
public static int CallIntMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
