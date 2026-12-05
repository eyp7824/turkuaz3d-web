package com.sesliyardim.app
import org.junit.Test
import org.junit.Assert.*
class CommandsTest{
 @Test fun commands(){assertEquals("annemi ara",Commands.stripWake("Hey Asistan, annemi ara.","asistan"));assertEquals("annemi",Commands.callTarget("annemi ara"));assertNull(Commands.stripWake("televizyonda asistan var","asistan"));assertNull(Commands.callTarget("112 ara"));assertTrue("ahmeti" in Commands.nameForms("Ahmet"));assertEquals(1.0,Commands.cosine(doubleArrayOf(1.0,2.0),doubleArrayOf(1.0,2.0)),0.0001)}
}
