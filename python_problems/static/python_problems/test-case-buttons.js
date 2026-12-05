document.addEventListener('DOMContentLoaded', () => {
   // Test case selector.
   const problemTestCaseElements = document.getElementsByClassName('problemTestCaseContent');
   const problemTestCaseLength = problemTestCaseElements.length;
   const problemTestCaseSelect = document.getElementById('problemTestCaseSelect');
   const copyProblemTestCasesBtn = document.getElementById('copyProblemTestCasesBtn');
   const clipboardNode = document.getElementById('clipboardProblemTestCases');
   const clipboardProblemTestCases = clipboardNode ? clipboardNode.innerText : '';
   const problemTestCaseUpdateLink = document.getElementById('problemTestCaseUpdateLink');
   const currentUserId = problemTestCaseUpdateLink?.dataset.currentUserId || '';

   function initializeTestCaseValueToggles() {
      const values = document.querySelectorAll('[data-test-case-collapsible]');

      values.forEach((value, index) => {
         if (value.scrollHeight <= value.clientHeight) {
            return;
         }

         if (value.nextElementSibling?.classList.contains('test-case-value-toggle')) {
            return;
         }

         const valueId = value.id || `test-case-value-${index + 1}`;
         value.id = valueId;

         const toggle = document.createElement('button');
         toggle.type = 'button';
         toggle.className = 'btn btn-link btn-sm p-0 mb-2 test-case-value-toggle';
         toggle.textContent = 'Show more';
         toggle.setAttribute('aria-controls', valueId);
         toggle.setAttribute('aria-expanded', 'false');
         toggle.addEventListener('click', () => {
            const isExpanded = value.classList.toggle('is-expanded');
            toggle.textContent = isExpanded ? 'Show less' : 'Show more';
            toggle.setAttribute('aria-expanded', String(isExpanded));
         });
         value.insertAdjacentElement('afterend', toggle);
      });
   }

   document.querySelectorAll('.test-case-explanation-wrap-toggle').forEach((toggle) => {
      const explanation = document.getElementById(toggle.getAttribute('aria-controls'));
      const icon = toggle.querySelector('i');

      toggle.addEventListener('click', () => {
         const isWrapped = explanation.classList.toggle('is-wrapped');
         const label = isWrapped ? 'Disable word wrap' : 'Enable word wrap';
         toggle.setAttribute('aria-label', label);
         toggle.title = label;
         icon.classList.toggle('fa-text-width', isWrapped);
         icon.classList.toggle('fa-align-left', !isWrapped);
      });
   });

   initializeTestCaseValueToggles();

   // Collapsable paragraph.
   const problemTestCasesWrapper = document.getElementById('problemTestCases');
   if (!problemTestCasesWrapper) {
      return;
   }
   const problemTestCaseCollapse = new bootstrap.Collapse(problemTestCasesWrapper, { toggle: false });
   const problemTestCaseToggle = document.querySelector('[data-bs-target="#problemTestCases"]');
   const icon = problemTestCaseToggle.querySelector('i');
   const isProblemTestCaseVisible = localStorage.getItem('problemTestCaseState') !== 'false';
   isProblemTestCaseVisible ? problemTestCaseCollapse.show() : problemTestCaseCollapse.hide();

   problemTestCasesWrapper.addEventListener('shown.bs.collapse', () => {
      localStorage.setItem('problemTestCaseState', 'true');
      icon.classList.replace('fa-chevron-down', 'fa-chevron-up');
      problemTestCaseToggle.setAttribute('aria-expanded', 'true');
   });

   problemTestCasesWrapper.addEventListener('hidden.bs.collapse', () => {
      localStorage.setItem('problemTestCaseState', 'false');
      icon.classList.replace('fa-chevron-up', 'fa-chevron-down');
      problemTestCaseToggle.setAttribute('aria-expanded', 'false');
   });

   function buildActionUrl(linkElement, problemTestCaseId, selectedTestCaseElementId) {
      if (!linkElement?.dataset.urlTemplate) {
         return null;
      }

      const baseUrl = linkElement.dataset.urlTemplate.replace('/0/', `/${problemTestCaseId}/`);
      const currentHref = linkElement.getAttribute('href') || '';
      const currentUrl = new URL(currentHref, window.location.origin);
      const nextUrl = (
         linkElement.dataset.nextUrl
         || currentUrl.searchParams.get('next')
         || window.location.pathname
      );
      const nextUrlWithSelectedTestCase = nextUrl
         ? `${nextUrl.split('#')[0]}#${selectedTestCaseElementId}`
         : '';

      if (!nextUrlWithSelectedTestCase) {
         return baseUrl;
      }

      const params = new URLSearchParams({
         next: nextUrlWithSelectedTestCase,
      });

      return `${baseUrl}?${params.toString()}`;
   }

   if (problemTestCaseSelect) {
      for (let index = 1; index < problemTestCaseLength + 1; index++) {
         const option = document.createElement('option');
         option.value = index;
         option.textContent = `Case ${index}`;
         problemTestCaseSelect.appendChild(option);
      }

      problemTestCaseSelect.addEventListener('change', () => {
         showProblemTestCase(Number(problemTestCaseSelect.value));
      });
   }

   function showProblemTestCase(idx) {
      for (let problemTestCase of problemTestCaseElements) {
         problemTestCase.style.display = 'none';
      }

      const selectedProblemTestCase = document.getElementById(`problemTestCase-${idx}`);
      selectedProblemTestCase.style.display = 'block';
      problemTestCaseSelect.value = String(idx);
      initializeTestCaseValueToggles();

      if (problemTestCaseUpdateLink) {
         const selectedProblemTestCaseId = selectedProblemTestCase?.dataset.problemTestCaseId || '';
         const selectedOwnerId = selectedProblemTestCase?.dataset.ownerId || '';
         const selectedSource = selectedProblemTestCase?.dataset.source || '';
         const isCurrentUserOwner = (
            Boolean(currentUserId)
            && currentUserId === selectedOwnerId
         );
         const isSharedCase = selectedSource === 'shared';

         if (isSharedCase && isCurrentUserOwner && selectedProblemTestCaseId) {
            problemTestCaseUpdateLink.classList.remove('d-none');
            const updateHref = buildActionUrl(
               problemTestCaseUpdateLink,
               selectedProblemTestCaseId,
               selectedProblemTestCase.id
            );
            if (updateHref) {
               problemTestCaseUpdateLink.href = updateHref;
            }
         } else {
            problemTestCaseUpdateLink.classList.add('d-none');
         }
      }

   };

   if (problemTestCaseLength > 0) {
      const hashTestCase = document.getElementById(window.location.hash.slice(1));
      const hashTestCaseIndex = Array.from(problemTestCaseElements).indexOf(hashTestCase);
      showProblemTestCase(hashTestCaseIndex >= 0 ? hashTestCaseIndex + 1 : 1);
   }

   if (copyProblemTestCasesBtn) {
      copyProblemTestCasesBtn.addEventListener('click', () => {
         navigator.clipboard.writeText(clipboardProblemTestCases)
            .then(() => {
               copyProblemTestCasesBtn.classList.replace('btn-secondary', 'btn-success');
               copyProblemTestCasesBtn.innerHTML = '<i class="fas fa-check"></i> Copied!';
               setTimeout(() => {
                  copyProblemTestCasesBtn.innerHTML = '<i class="far fa-copy"></i> Copy';
                  copyProblemTestCasesBtn.classList.replace('btn-success', 'btn-secondary');
               }, 2000);
            });
      });
   }

   document.querySelectorAll('.preview-content-btn').forEach((previewContentBtn) => {
      const testCase = previewContentBtn.closest('.problemTestCaseContent');
      const previewContents = testCase.querySelectorAll('.previewContent');
      const setPreviewVisibility = (isVisible) => {
         previewContents.forEach((content) => {
            content.style.display = isVisible ? '' : 'none';
         });
      };

      previewContentBtn.addEventListener('change', (event) => {
         setPreviewVisibility(event.target.checked);
      });

      setPreviewVisibility(previewContentBtn.checked);
   });
})
