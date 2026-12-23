---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetStringUTFChars.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetStringUTFChars.html"
source_sha256: d853ee0c2c84eba52f31da53c644e47104bf5971a5fe4abbf5bb981b1a1cca4a
---

# [AndroidJNI](AndroidJNI.md).GetStringUTFChars

## Declaration

```csharp
public static string GetStringUTFChars(IntPtr str);
```

### Description

Returns a managed string object representing the string in modified UTF-8 encoding.

This method is a modification of the original `GetStringUTFChars`, which returns a pointer to an array of bytes.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
