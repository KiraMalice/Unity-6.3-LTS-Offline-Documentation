---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/android-high-level-api-code-examples.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/android-high-level-api-code-examples.html"
source_sha256: 5bb72b4d3baa3686fc69ec12be63857ff418d0cf8ec8aaaccccaab629b8320ea
---

# Code examples: Call Java/Kotlin code from C# scripts

Unity provides high-level APIs such as `AndroidJavaObject`, `AndroidJavaClass`, `AndroidJavaProxy`, and `AndroidApplication` that allow you to interact with Java/Kotlin code from C# scripts.

The following code examples demonstrate how to use these APIs.

## Example 1: Get the hash code for a Java string

The following code example creates an instance of [java.lang.String](http://developer.android.com/reference/java/lang/String.html) initialized with a [string](http://developer.android.com/reference/java/lang/String.html#String(java.lang.StringBuilder)), and retrieves the [hash value](http://developer.android.com/reference/java/lang/String.html#hashCode()) for that string.

```
using UnityEngine;
public class JavaExamples
{
    public static int GetJavaStringHashCode(string text)
    {
        using (AndroidJavaObject jo = new AndroidJavaObject("java.lang.String", text))
        {
            int hash = jo.Call<int>("hashCode");
            return hash;
        }
    }
}
```

This example:

1. Creates an `AndroidJavaObject` that represents a [java.lang.String](http://developer.android.com/reference/java/lang/String.html).
2. The `AndroidJavaObject` constructor takes at least one parameter, which is the name of the class to construct an instance of. Any parameters after the class name are for the constructor call on the object, in this case the `text` parameter from `GetJavaStringHashCode`.
3. Calls [hashCode()](https://developer.android.com/reference/java/lang/String.html#hashCode()) to get the hash code of the string. This call uses the `int` generic type parameter for `Call` because `hashCode()` returns the hash code as an integer.

**Note**: You can’t use dotted notation to instantiate a nested Java class. You must use the `$` separator to instantiate inner classes. For example, Use `android.view.ViewGroup$LayoutParams` or `android/view/ViewGroup$LayoutParams`, where the `LayoutParams` class is nested in the `ViewGroup` class.

## Example 2: Retrieve the application’s cache directory

The following code example retrieves the cache directory for the current application in C# using the `AndroidApplication` class.

```
using UnityEngine;
using UnityEngine.Android;

public class JavaExamples
{
    public static string GetApplicationCacheDirectory()
    {
        using var javaFile = AndroidApplication.currentActivity.Call<AndroidJavaObject>("getCacheDir");
        var cacheDirectory = javaFile.Call<string>("getCanonicalPath");
        return cacheDirectory;
    }
}
```

This example:

1. Uses `AndroidApplication.currentActivity` to access the current Android activity, without explicitly creating `AndroidJavaClass` or `AndroidJavaObject` instances.
2. Calls [getCacheDir()](http://developer.android.com/reference/android/content/Context.html#getCacheDir()) on the Activity object, which returns a [File](https://developer.android.com/reference/java/io/File.html) object that represents the cache directory.
3. Calls [getCanonicalPath()](http://developer.android.com/reference/java/io/File.html#getCanonicalPath()) on the File object can to get the cache directory as a string.

**Note**: This example is for reference purposes. Instead, to access the application’s cache and file directory use the [Application.temporaryCachePath](../ScriptReference/Application-temporaryCachePath.md) and [Application.persistentDataPath](../ScriptReference/Application-persistentDataPath.md) APIs.

## Additional resources

- [Calling C# code from Java and Kotlin plug-in code](android-plugins-csharp-code-from-java-kotlin.md)
- [Supported data types for Java/Kotlin and C# code](android-datatypes-java-kotlin-csharp.md)
- [Best practices for calling Java/Kotlin code](android-call-java-kotlin-code-best-practices.md)
- [Example: Create and use Kotlin source plug-in](AndroidJavaSourcePlugins.md#CreateUseKotlinSourcePlugin)
