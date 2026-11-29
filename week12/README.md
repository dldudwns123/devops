주차별 .md 파일 업로드 방법 변경
ex)
- git switch main && git pull --ff-only
- git switch -c week12-report
- mkdir -p week12 && nano week12/README.md
- git add week12 && git commit -m "week12: 깃허브 액션"
- git push -u origin week12-report
- gh pr create --fill && gh pr checks --watch
- gh pr merge --squash --delete-branch
- git switch main && git pull --ff-only
- git tag week12 && git push origin week12
