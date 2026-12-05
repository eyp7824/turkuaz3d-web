package com.sesliyardim.app

import java.text.Normalizer
import java.util.Locale
import kotlin.math.sqrt

object Commands {
    fun norm(s: String): String = Normalizer.normalize(s.lowercase(Locale("tr", "TR")), Normalizer.Form.NFD)
        .replace(Regex("\\p{M}+"), "").replace('ı','i').replace(Regex("[^a-z0-9 ]"), " ").trim().replace(Regex(" +"), " ")
    fun stripWake(s: String, wake: String): String? {
        val input = norm(s).removePrefix("hey ")
        val w = norm(wake)
        if (w.isBlank()) return null
        val variants = if (w == "chatgpt" || w == "chat gpt") listOf(w,"chat gpt","chatgpt","cet ci pi ti","cet cipiti","cat ce pe te","cat gpt","cet gpt","cet ce pe te") else listOf(w)
        for (v in variants.sortedByDescending { it.length }) {
            if (input == v) return ""
            if (input.startsWith("$v ")) return input.removePrefix("$v ").trim()
        }
        return null
    }
    fun callTarget(s: String): String? {
        var n = norm(s)
        for (suf in listOf(" telefon et"," telefon ac"," aramak istiyorum"," aramak istiyorum"," arar misin"," ara"," cagir"," ac")) {
            if (n.endsWith(suf)) { n = n.removeSuffix(suf).trim(); return n.takeIf { it.isNotBlank() && !it.any(Char::isDigit) } }
        }
        return null
    }
    fun nameForms(s: String): Set<String> {
        val n = norm(s)
        return setOf(n, n+"i", n+"u", n+"yi", n+"yu", n+"ni", n+"nu")
    }
    fun cosine(a: DoubleArray, b: DoubleArray): Double {
        if (a.size != b.size || a.isEmpty()) return -1.0
        val aa=a.sumOf{it*it}; val bb=b.sumOf{it*it}
        if (aa<=0 || bb<=0) return -1.0
        return a.indices.sumOf { a[it]*b[it] } / sqrt(aa*bb)
    }
}
