// statusCheck — script.js
// Minimal JavaScript. No tracking. No external requests. No cookies.

(function () {
  "use strict";

  // Insert current year into footer elements with class "year"
  var yearEls = document.getElementsByClassName("year");
  if (yearEls.length > 0) {
    var currentYear = new Date().getFullYear().toString();
    for (var i = 0; i < yearEls.length; i++) {
      yearEls[i].textContent = currentYear;
    }
  }
})();
