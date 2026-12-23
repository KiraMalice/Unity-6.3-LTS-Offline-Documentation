---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.html"
source_sha256: f5096ab69f7f167611811fdf51ae3acb978e3c7fbe8a8210345cb77f7ce1df2d
---

# SystemLanguage

enumeration

## Declaration

```csharp

```

### Description

The language the user's operating system is running in. Returned by Application.systemLanguage.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the French language
        if (Application.systemLanguage == SystemLanguage.French)
        {
            //Outputs into console that the system is French
            Debug.Log("This system is in French. ");
        }
        //Otherwise, if the system is English, output the message in the console
        else if (Application.systemLanguage == SystemLanguage.English)
        {
            Debug.Log("This system is in English. ");
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Afrikaans](SystemLanguage.Afrikaans.md) | Indicates that the operating system's language is Afrikaans. |
| [Arabic](SystemLanguage.Arabic.md) | Indicates that the operating system's language is Arabic. |
| [Basque](SystemLanguage.Basque.md) | Indicates that the operating system's language is Basque. |
| [Belarusian](SystemLanguage.Belarusian.md) | Indicates that the operating system's language is Belarusian. |
| [Bulgarian](SystemLanguage.Bulgarian.md) | Indicates that the operating system's language is Bulgarian. |
| [Catalan](SystemLanguage.Catalan.md) | Indicates that the operating system's language is Catalan. |
| [Chinese](SystemLanguage.Chinese.md) | Indicates that the operating system's language is Chinese. |
| [Czech](SystemLanguage.Czech.md) | Indicates that the operating system's language is Czech. |
| [Danish](SystemLanguage.Danish.md) | Indicates that the operating system's language is Danish. |
| [Dutch](SystemLanguage.Dutch.md) | Indicates that the operating system's language is Dutch. |
| [English](SystemLanguage.English.md) | Indicates that the operating system's language is English. |
| [Estonian](SystemLanguage.Estonian.md) | Indicates that the operating system's language is Estonian. |
| [Faroese](SystemLanguage.Faroese.md) | Indicates that the operating system's language is Faroese. |
| [Finnish](SystemLanguage.Finnish.md) | Indicates that the operating system's language is Finnish. |
| [French](SystemLanguage.French.md) | Indicates that the operating system's language is French. |
| [German](SystemLanguage.German.md) | Indicates that the operating system's language is German. |
| [Greek](SystemLanguage.Greek.md) | Indicates that the operating system's language is Greek. |
| [Hebrew](SystemLanguage.Hebrew.md) | Indicates that the operating system's language is Hebrew. |
| [Icelandic](SystemLanguage.Icelandic.md) | Indicates that the operating system's language is Icelandic. |
| [Indonesian](SystemLanguage.Indonesian.md) | Indicates that the operating system's language is Indonesian. |
| [Italian](SystemLanguage.Italian.md) | Indicates that the operating system's language is Italian. |
| [Japanese](SystemLanguage.Japanese.md) | Indicates that the operating system's language is Japanese. |
| [Korean](SystemLanguage.Korean.md) | Indicates that the operating system's language is Korean. |
| [Latvian](SystemLanguage.Latvian.md) | Indicates that the operating system's language is Latvian. |
| [Lithuanian](SystemLanguage.Lithuanian.md) | Indicates that the operating system's language is Lithuanian. |
| [Norwegian](SystemLanguage.Norwegian.md) | Indicates that the operating system's language is Norwegian. |
| [Polish](SystemLanguage.Polish.md) | Indicates that the operating system's language is Polish. |
| [Portuguese](SystemLanguage.Portuguese.md) | Indicates that the operating system's language is Portuguese. |
| [Romanian](SystemLanguage.Romanian.md) | Indicates that the operating system's language is Romanian. |
| [Russian](SystemLanguage.Russian.md) | Indicates that the operating system's language is Russian. |
| [SerboCroatian](SystemLanguage.SerboCroatian.md) | Indicates that the operating system's language is Serbo-Croatian. |
| [Slovak](SystemLanguage.Slovak.md) | Indicates that the operating system's language is Slovak. |
| [Slovenian](SystemLanguage.Slovenian.md) | Indicates that the operating system's language is Slovenian. |
| [Spanish](SystemLanguage.Spanish.md) | Indicates that the operating system's language is Spanish. |
| [Swedish](SystemLanguage.Swedish.md) | Indicates that the operating system's language is Swedish. |
| [Thai](SystemLanguage.Thai.md) | Indicates that the operating system's language is Thai. |
| [Turkish](SystemLanguage.Turkish.md) | Indicates that the operating system's language is Turkish. |
| [Ukrainian](SystemLanguage.Ukrainian.md) | Indicates that the operating system's language is Ukrainian. |
| [Vietnamese](SystemLanguage.Vietnamese.md) | Indicates that the operating system's language is Vietnamese. |
| [ChineseSimplified](SystemLanguage.ChineseSimplified.md) | Indicates that the operating system's language is ChineseSimplified. |
| [ChineseTraditional](SystemLanguage.ChineseTraditional.md) | Indicates that the operating system's language is ChineseTraditional. |
| [Hindi](SystemLanguage.Hindi.md) | Indicates that the operating system's language is Hindi. |
| [Unknown](SystemLanguage.Unknown.md) | Indicates that the operating system's language is unknown. |
| [Hungarian](SystemLanguage.Hungarian.md) | Indicates that the operating system's language is Hungarian. |
