.PHONY: test verify run clean

test:
	python3 -m unittest discover -s tests -v

verify:
	python3 -m unittest discover -s tests -v
	python3 -m verification.verify_api

run:
	python3 -m app.server

clean:
	rm -f notes.db
