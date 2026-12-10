from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get("CHROME_PATH"))
 p=b.new_page(has_touch=True)
 errors=[]
 p.on("pageerror",lambda e:errors.append(str(e)))
 url=Path("story.html").resolve().as_uri()
 for width in [320,360,390,1200]:
  p.set_viewport_size(dict(width=width,height=800))
  p.goto(url+"#story-1")
  for j in range(18):
   p.wait_for_function("i=="+str(j))
   assert p.evaluate("document.body.scrollWidth<=innerWidth"),j
   if j==3:
    cell=p.get_by_role("button",name="সারি ১ কলাম ১",exact=True)
    for action,count,state in [("remove","৮","false"),("restore","৯","true")]:
     if width<400: cell.tap()
     else: cell.press("Space")
     assert cell.get_attribute("aria-pressed")==state,action
     assert count+"টি" in p.locator("output").inner_text(),action
   if j==10:
    p.get_by_text("শুরু থেকে",exact=True).click()
    p.get_by_text("এক ধাপ শেখাও").click()
    assert p.evaluate("w")==[.5,0]
    p.get_by_text("এক ধাপ শেখাও").click()
    assert p.evaluate("w")==[.5,-.5]
   if j==14:
    p.get_by_role("slider").press("ArrowLeft")
    assert "৭.২৯" in p.locator("output").inner_text()
    assert "১৬.২" in p.locator("output").inner_text()
   if j==16:
    diagram=p.locator("#stage pre")
    def grids():
     return [line.split("     ") for line in diagram.inner_text().splitlines()[1:]]
    left=grids()
    p.get_by_role("button",name="ডানে আঁকা").click()
    right=grids()
    assert len(left)==len(right)==5
    assert all(a[1]==b[1] for a,b in zip(left,right))
    assert left[3]==["১ ১ ০ ০ ০","০ ১ ১ ০ ০"]
    assert right[3]==["০ ০ ০ ১ ১","০ ১ ১ ০ ০"]
    assert p.evaluate("document.body.scrollWidth<=innerWidth")
   if j==17:
    for l in "AB":p.get_by_role("button",name=l,exact=True).click()
    assert "L A B" in p.locator("output").inner_text()
   if width<400:
    p.locator("#forward").tap()
   else:
    p.locator("#forward").press("Enter")
   p.wait_for_function("i=="+str((j+1)%18)+" && document.activeElement.id==='title'")
 p.goto(url+"#32")
 p.wait_for_url("**/practice.html#32")
 assert p.evaluate("page")==31
 assert not errors,errors
 print("18 chapters, training, LAB, legacy navigation passed")
